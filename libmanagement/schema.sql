create database if not exists library_db;
use library_db;
create table if not exists category(
    id int auto_increment primary key,
    categoryname varchar(100) not null unique
);
create table if not exists book(
    bookId int auto_increment primary key,
    name varchar(200) not null,
    author varchar(150)not null,
    price decimal(10,2) not null,
    catId int not null,
    foreign key (catId) references category(id)
    on delete restrict
);